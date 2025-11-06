import React, { useState } from 'react'
import { Link } from 'react-router-dom'

const Games = () => {
  const [games, setGames] = useState([
    { id: 1, title: '超级马里奥兄弟', category: '动作', description: '经典平台跳跃游戏', image: 'https://picsum.photos/seed/game1/400/200' },
    { id: 2, title: '塞尔达传说', category: '冒险', description: '开放世界冒险标杆', image: 'https://picsum.photos/seed/game2/400/200' },
    { id: 3, title: '俄罗斯方块', category: '益智', description: '永不过时的经典', image: 'https://picsum.photos/seed/game3/400/200' },
    { id: 4, title: '街头霸王', category: '格斗', description: '格斗游戏代名词', image: 'https://picsum.photos/seed/game4/400/200' },
    { id: 5, title: '最终幻想', category: 'RPG', description: '史诗级角色扮演', image: 'https://picsum.photos/seed/game5/400/200' },
    { id: 6, title: '实况足球', category: '体育', description: '真实足球体验', image: 'https://picsum.photos/seed/game6/400/200' },
  ])

  const [filter, setFilter] = useState('all')

  const categories = ['all', '动作', '冒险', '益智', '格斗', 'RPG', '体育']

  const filteredGames = filter === 'all'
    ? games
    : games.filter(game => game.category === filter)

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '30px' }}>
        <h2 style={{ color: 'white', fontSize: '2rem' }}>游戏库</h2>
        <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
          {categories.map(category => (
            <button
              key={category}
              onClick={() => setFilter(category)}
              style={{
                padding: '8px 16px',
                border: 'none',
                borderRadius: '20px',
                background: filter === category ? 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' : 'rgba(255, 255, 255, 0.2)',
                color: 'white',
                fontSize: '0.9rem',
                fontWeight: '600',
                cursor: 'pointer',
                transition: 'all 0.3s ease'
              }}
            >
              {category === 'all' ? '全部' : category}
            </button>
          ))}
        </div>
      </div>

      <div className="games-grid">
        {filteredGames.map(game => (
          <Link key={game.id} to={`/game/${game.id}`} style={{ textDecoration: 'none' }}>
            <div className="game-card">
              <img src={game.image} alt={game.title} />
              <div className="game-card-content">
                <h3>{game.title}</h3>
                <p>{game.description}</p>
                <div className="game-card-footer">
                  <span className="category-badge">{game.category}</span>
                  <button className="play-btn">开始游戏</button>
                </div>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

export default Games
