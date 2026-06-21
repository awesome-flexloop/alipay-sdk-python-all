#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOperationDeliverQueryModel(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    channel_code: Optional[str] = None
    parameter_info: Optional[str] = None
    query_str: Optional[str] = None
    scene_code: Optional[str] = None
    template_code: Optional[str] = None
