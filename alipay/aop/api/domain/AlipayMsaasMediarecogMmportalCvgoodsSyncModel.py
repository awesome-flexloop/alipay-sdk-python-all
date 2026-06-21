#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CVGoodsInfo import CVGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalCvgoodsSyncModel(AlipayModel):
    apply_id: Optional[str] = None
    audit_time: Optional[str] = None
    ext_info: Optional[str] = None
    goods_info: Optional[CVGoodsInfo] = None
    goods_type: Optional[str] = None
    isv_pid: Optional[str] = None
