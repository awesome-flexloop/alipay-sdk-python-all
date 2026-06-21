#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CheckResultList import CheckResultList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiQualityTestShieldResultSyncModel(AlipayModel):
    batch_no: Optional[str] = None
    check_result_list: Optional[List[CheckResultList]] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_style: Optional[str] = None
    shop_id: Optional[str] = None
