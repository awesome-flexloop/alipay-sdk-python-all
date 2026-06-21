#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppVersionInfo(AlipayModel):
    app_version: Optional[str] = None
    base_audit: Optional[str] = None
    bundle_id: Optional[str] = None
    can_release: Optional[str] = None
    create_time: Optional[str] = None
    promote_audit: Optional[str] = None
    version_description: Optional[str] = None
    version_status: Optional[str] = None
