# services/gateway/app/telemetry/otel.py
from fastapi import FastAPI
from opentelemetry import metrics, trace
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.sdk.resources import Resource


def configure_telemetry(app: FastAPI, service_version: str) -> None:
    resource = Resource.create({"service.name": "pulseledger-gateway", "service.version": service_version})
    exporter = OTLPMetricExporter(endpoint="otel-collector.monitoring.svc.cluster.local:4317", insecure=True)
    reader = PeriodicExportingMetricReader(exporter, export_interval_millis=10000)
    metrics.set_meter_provider(MeterProvider(resource=resource, metric_readers=[reader]))
    FastAPIInstrumentor.instrument_app(app, excluded_urls="/health/live,/health/ready")
