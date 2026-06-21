#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseSaasAiUseModel(AlipayModel):
    app_name: Optional[str] = None
    attribute: Optional[str] = None
    field_name: Optional[str] = None
    param: Optional[str] = None
    service_code: Optional[str] = None
    uri: Optional[str] = None
