#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportIndexDTO(AlipayModel):
    app_version: Optional[str] = None
    cert_md_5: Optional[str] = None
    detect_report_pdf_url: Optional[str] = None
    detect_time: Optional[str] = None
    developer: Optional[str] = None
    md_5: Optional[str] = None
    name: Optional[str] = None
    package_name: Optional[str] = None
    platform: Optional[str] = None
    privacy_policy: Optional[str] = None
    sdk_sum: Optional[str] = None
    sign_certificate: Optional[str] = None
    size: Optional[str] = None
    target_sdk_version: Optional[str] = None
    task_id: Optional[str] = None
    ut_name: Optional[str] = None
