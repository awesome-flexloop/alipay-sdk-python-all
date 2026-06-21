#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodSerprogressSyncModel(AlipayModel):
    ant_ser_contract_no: Optional[str] = None
    ant_ser_prod_no: Optional[str] = None
    biz_data: Optional[str] = None
    change_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    ser_biz_no: Optional[str] = None
    ser_biz_type: Optional[str] = None
    status: Optional[str] = None
