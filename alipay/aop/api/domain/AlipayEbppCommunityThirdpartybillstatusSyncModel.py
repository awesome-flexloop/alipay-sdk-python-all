#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityThirdpartybillstatusSyncModel(AlipayModel):
    alipay_uid: Optional[str] = None
    biz_no: Optional[str] = None
    open_id: Optional[str] = None
    paid_amount: Optional[str] = None
    pay_no: Optional[str] = None
    status: Optional[str] = None
