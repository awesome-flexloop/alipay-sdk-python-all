#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarfinPreMortgageInfo import CarfinPreMortgageInfo
from alipay.aop.api.domain.XhExpressPostInfo import XhExpressPostInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinMortgageapplystatusNotifyModel(AlipayModel):
    current_status: Optional[str] = None
    jksxh: Optional[str] = None
    mortgage_no: Optional[str] = None
    out_mortgage_no: Optional[str] = None
    pre_mortgage_info: Optional[CarfinPreMortgageInfo] = None
    proxy_invalid_file_list: Optional[str] = None
    receiver_info: Optional[XhExpressPostInfo] = None
    refuse_msg: Optional[str] = None
    status: Optional[str] = None
    supple_agreement_list: Optional[str] = None
    supple_file_list: Optional[str] = None
