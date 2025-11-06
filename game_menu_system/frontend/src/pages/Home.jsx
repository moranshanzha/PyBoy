import React from 'react'
import { Link } from 'react-router-dom'

const Home = () => {
  return (
    <div>
      <section className="hero-section">
        <h1>欢迎来到游戏菜单界面系统</h1>
        <p>探索精彩游戏世界，享受极致游戏体验</p>
        <Link to="/games" className="btn btn-primary">
          开始探索游戏库
        </Link>
      </section>

      <section>
        <h2 style={{ color: 'white', marginBottom: '30px', fontSize: '2rem' }}>
          热门游戏推荐
        </h2>
        <div className="games-grid">
          {/* 示例游戏卡片 */}
          <div className="game-card">
            <img src="https://picsum.photos/seed/game1/400/200" alt="游戏1" />
            <div className="game-card-content">
              <h3>超级马里奥兄弟</h3>
              <p>经典的平台跳跃游戏，陪伴无数玩家成长</p>
              <div className="game-card-footer">
                <span className="category-badge">动作</span>
                <button className="play-btn">开始游戏</button>
              </div>
            </div>
          </div>

          <div className="game-card">
            <img src="https://picsum.photos/seed/game2/400/200" alt="游戏2" />
            <div className="game-card-content">
              <h3>塞尔达传说</h3>
              <p>开放世界冒险游戏的标杆之作</p>
              <div className="game-card-footer">
                <span className="category-badge">冒险</span>
                <button className="play-btn">开始游戏</button>
              </div>
            </div>
          </div>

          <div className="game-card">
            <img src="https://picsum.photos/seed/game3/400/200" alt="游戏3" />
            <div className="game-card-content">
              <h3>俄罗斯方块</h3>
              <p>永不过时的经典 puzzle 游戏</p>
              <div className="game-card-footer">
                <span className="category-badge">益智</span>
                <button className="play-btn">开始游戏</button>
              </div>
            </div>
          </div>

          <div className="game-card">
            <img src="https://picsum.photos/seed/game4/400/200" alt="游戏4" />
            <div className="game-card-content">
              <h3>街头霸王</h3>
              <p>格斗游戏的代名词，竞技性十足</p>
              <div className="game-card-footer">
                <span className="category-badge">格斗</span>
                <button className="play-btn">开始游戏</button>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home
