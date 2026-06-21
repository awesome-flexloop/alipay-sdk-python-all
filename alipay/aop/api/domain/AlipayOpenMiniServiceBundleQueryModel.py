#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniServiceBundleQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    service_code: Optional[str] = None
