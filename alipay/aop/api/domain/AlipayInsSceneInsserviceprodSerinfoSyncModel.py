#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodSerinfoSyncModel(AlipayModel):
    ant_ser_prod_no: Optional[str] = None
    ser_biz_no: Optional[str] = None
    ser_biz_type: Optional[str] = None
    service_info: Optional[str] = None
