import { useEffect, useState } from 'react'

export default function BlogPage() {
  const [posts, setPosts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch('http://127.0.0.1:8000/api/blog/posts/')
      .then((res) => {
        if (!res.ok) throw new Error('Failed to fetch blog posts')
        return res.json()
      })
      .then((data) => {
        setPosts(Array.isArray(data) ? data : data.results ?? [])
        setLoading(false)
      })
      .catch((err) => {
        setError(err.message)
        setLoading(false)
      })
  }, [])

  if (loading) return <div className="p-6 text-slate-600">Loading posts…</div>
  if (error) return <div className="p-6 text-red-600">Error: {error}</div>

  return (
    <div className="space-y-4 p-6">
      <h1 className="text-2xl font-semibold text-slate-900">Blog Posts</h1>
      {posts.length === 0 ? (
        <p className="text-slate-500">No posts found.</p>
      ) : (
        <div className="space-y-3">
          {posts.map((post) => (
            <article
              key={post.id}
              className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm"
            >
              <h2 className="text-lg font-semibold text-slate-900">{post.title}</h2>
              <p className="mt-1 text-sm text-slate-600">{post.body}</p>
              <p className="mt-2 text-xs text-slate-400">
                By {post.author_username ?? post.author}
              </p>
            </article>
          ))}
        </div>
      )}
    </div>
  )
}