#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAliminiabilityprodJsapiQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    en_name: Optional[str] = None
    instance_version: Optional[str] = None
