#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteInfo(AlipayModel):
    account: Optional[str] = None
    auth_letter_image: Optional[str] = None
    download: Optional[str] = None
    icp_no: Optional[str] = None
    icp_org_name: Optional[str] = None
    icp_service_name: Optional[str] = None
    market: Optional[str] = None
    password: Optional[str] = None
    remark: Optional[str] = None
    remark_image: Optional[str] = None
    screenshot_image: Optional[str] = None
    site_domain: Optional[str] = None
    site_name: Optional[str] = None
    site_type: Optional[str] = None
    site_url: Optional[str] = None
    status: Optional[str] = None
    tiny_app_id: Optional[str] = None
