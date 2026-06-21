#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundRecordVO import RefundRecordVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundInfoVO(AlipayModel):
    refund_list: Optional[List[RefundRecordVO]] = None
