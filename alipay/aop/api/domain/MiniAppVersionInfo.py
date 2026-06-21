#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MiniAppClientVersionInfo import MiniAppClientVersionInfo
from alipay.aop.api.domain.MiniAppPackageInfo import MiniAppPackageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppVersionInfo(AlipayModel):
    android_client_version_info: Optional[MiniAppClientVersionInfo] = None
    app_version: Optional[str] = None
    audit_package: Optional[MiniAppPackageInfo] = None
    build_task_log: Optional[str] = None
    coverage_package: Optional[MiniAppPackageInfo] = None
    coverage_rate: Optional[str] = None
    error_msg: Optional[str] = None
    ios_client_version_info: Optional[MiniAppClientVersionInfo] = None
    preonline_package: Optional[MiniAppPackageInfo] = None
    security_scan_result: Optional[str] = None
    status: Optional[str] = None
    trial_package: Optional[MiniAppPackageInfo] = None
