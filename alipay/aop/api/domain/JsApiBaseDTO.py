#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JsApiBaseDTO(AlipayModel):
    appx_min_version: Optional[str] = None
    bundle_id: Optional[str] = None
    bundle_min_version: Optional[str] = None
    cn_name: Optional[str] = None
    demo_url: Optional[str] = None
    description: Optional[str] = None
    en_name: Optional[str] = None
    general: Optional[str] = None
    is_async: Optional[str] = None
    jsapi_version: Optional[str] = None
    open_range: Optional[str] = None
    owner: Optional[str] = None
    sample_code: Optional[str] = None
