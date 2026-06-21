#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxExclusiveServiceOpenApiInfos(AlipayModel):
    appid: Optional[str] = None
    catalog_id: Optional[str] = None
    catalog_name: Optional[str] = None
    sepc_code: Optional[str] = None
    service_code: Optional[str] = None
    service_logo: Optional[str] = None
    service_name: Optional[str] = None
