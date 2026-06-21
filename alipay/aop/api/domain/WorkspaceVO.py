#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkspaceVO(AlipayModel):
    cloudbase_api_gateway: Optional[str] = None
    description: Optional[str] = None
    display_name: Optional[str] = None
    enable_cloud_invoke: Optional[str] = None
    enable_http: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    outside_id: Optional[str] = None
    product_id: Optional[str] = None
    product_status: Optional[str] = None
    region_name: Optional[str] = None
    status: Optional[str] = None
