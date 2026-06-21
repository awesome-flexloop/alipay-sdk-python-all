#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAliminiabilityprodJsapiModifyModel(AlipayModel):
    appx_min_version: Optional[str] = None
    bundle_id: Optional[str] = None
    bundle_min_version: Optional[str] = None
    demo_url: Optional[str] = None
    en_name: Optional[str] = None
    instance_version: Optional[str] = None
    owner: Optional[str] = None
    status: Optional[str] = None
