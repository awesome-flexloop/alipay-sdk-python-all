#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasInsuranceInstanceCreateormodifyModel(AlipayModel):
    channel: Optional[str] = None
    command: Optional[str] = None
    outer_goods_id: Optional[str] = None
    outer_instance_id: Optional[str] = None
    outer_tenant: Optional[str] = None
    outer_tenant_id: Optional[str] = None
