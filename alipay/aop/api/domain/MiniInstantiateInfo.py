#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniInstantiateInfo(AlipayModel):
    app_name: Optional[str] = None
    latest_version: Optional[str] = None
    latest_version_status: Optional[str] = None
    logo_url: Optional[str] = None
    mini_app_id: Optional[str] = None
    qr_code_url: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
    template_version: Optional[str] = None
