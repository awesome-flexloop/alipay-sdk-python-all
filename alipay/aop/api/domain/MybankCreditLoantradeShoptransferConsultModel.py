#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeShoptransferConsultModel(AlipayModel):
    biz_type: Optional[str] = None
    receive_alipay_id: Optional[str] = None
    taobao_id: Optional[str] = None
    trans_no: Optional[str] = None
    transfer_alipay_id: Optional[str] = None
