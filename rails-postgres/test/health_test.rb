ENV["RAILS_ENV"] = "test"
ENV["DATABASE_URL"] = "postgresql://127.0.0.1:1/disposable_template_test"
ENV["SECRET_KEY_BASE"] = "local-test-only-" * 8
require_relative "../config/environment"
require "minitest/autorun"
require "rack/mock"

class HealthTest < Minitest::Test
  def test_health_does_not_require_database_connection
    request = Rack::MockRequest.new(Rails.application)
    assert_equal 200, request.get("/health").status
    assert_equal 200, request.get("/").status
    assert_equal 404, request.get("/missing").status
  end
end
