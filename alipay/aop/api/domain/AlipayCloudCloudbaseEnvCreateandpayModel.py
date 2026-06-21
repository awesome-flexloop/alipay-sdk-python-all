#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseEnvCreateandpayModel(AlipayModel):
    biz_app_id: Optional[str] = None
    description: Optional[str] = None
    name: Optional[str] = None
    region: Optional[str] = None
    resource_spec_code: Optional[str] = None
