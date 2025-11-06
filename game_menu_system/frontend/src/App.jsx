import React from 'react'
import { BrowserRouter as Router, Route, Routes, Link } from 'react-router-dom'
import Home from './pages/Home'
import Games from './pages/Games'
import GameDetail from './pages/GameDetail'
import Profile from './pages/Profile'
import Login from './pages/Login'
import Register from './pages/Register'

function App() {
  return (
    <Router>
      <div className="app-container">
        <header>
          <nav>
            <Link to="/" className="logo">🎮 游戏菜单</Link>
            <ul className="nav-links">
              <li><Link to="/">首页</Link></li>
              <li><Link to="/games">游戏库</Link></li>
              <li><Link to="/profile">个人中心</Link></li>
            </ul>
            <div className="user-menu">
              <Link to="/login" className="btn btn-secondary">登录</Link>
              <Link to="/register" className="btn btn-primary">注册</Link>
            </div>
          </nav>
        </header>
        <main>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/games" element={<Games />} />
            <Route path="/game/:id" element={<GameDetail />} />
            <Route path="/profile" element={<Profile />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
          </Routes>
        </main>
        <footer className="footer">
          <div className="footer-content">
            <div className="footer-section">
              <h3>关于我们</h3>
              <p>专业的游戏菜单界面系统，为您提供最佳的游戏体验。</p>
            </div>
            <div className="footer-section">
              <h3>快速链接</h3>
              <ul>
                <li><Link to="/">首页</Link></li>
                <li><Link to="/games">游戏库</Link></li>
                <li><Link to="/profile">个人中心</Link></li>
              </ul>
            </div>
            <div className="footer-section">
              <h3>联系方式</h3>
              <ul>
                <li>邮箱: support@gamemenu.com</li>
                <li>电话: 400-123-4567</li>
              </ul>
            </div>
          </div>
          <div className="footer-bottom">
            <p>&copy; 2024 游戏菜单界面系统. All rights reserved.</p>
          </div>
        </footer>
      </div>
    </Router>
  )
}

export default App
