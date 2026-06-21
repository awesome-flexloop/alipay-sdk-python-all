#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechUnsubscribeModel(AlipayModel):
    app_name: Optional[str] = None
    ar_no: Optional[str] = None
    gmt_service: Optional[str] = None
    gmt_stop: Optional[str] = None
    out_biz_no: Optional[str] = None
    return_fee_amount: Optional[str] = None
    return_fee_currency: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    used_service_amount: Optional[str] = None
