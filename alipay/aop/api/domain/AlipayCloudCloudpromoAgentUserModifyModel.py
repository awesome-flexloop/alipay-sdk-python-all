#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAgentUserModifyModel(AlipayModel):
    cert_no: Optional[str] = None
    custom_id: Optional[str] = None
    instance_id: Optional[str] = None
    mobile: Optional[str] = None
    user_name: Optional[str] = None
