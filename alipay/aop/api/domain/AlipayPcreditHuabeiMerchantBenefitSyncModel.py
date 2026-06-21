#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiMerchantBenefitSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_operate: Optional[str] = None
    hb_instance_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    status: Optional[str] = None
