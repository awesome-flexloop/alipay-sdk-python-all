#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniDeveloppackageQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    deploy_version: Optional[str] = None
    developer_version: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    protocol: Optional[str] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
