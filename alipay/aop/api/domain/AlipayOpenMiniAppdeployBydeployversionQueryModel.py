#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAppdeployBydeployversionQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    deploy_version: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
