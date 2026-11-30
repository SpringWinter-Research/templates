class HealthController < ApplicationController
  def show
    render json: { status: "ok" }
  end

  def ready
    ActiveRecord::Base.connection_pool.with_connection { |connection| connection.select_value("SELECT 1") }
    render json: { database: "ready" }
  rescue ActiveRecord::ActiveRecordError, PG::Error
    render json: { database: "unavailable" }, status: :service_unavailable
  end

  def index
    render json: { message: "Hello from Rails" }
  end
end
