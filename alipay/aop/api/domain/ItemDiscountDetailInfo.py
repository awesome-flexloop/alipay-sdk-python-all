#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoItemConsultDetailInfo import PromoItemConsultDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDiscountDetailInfo(AlipayModel):
    buy_restrict: Optional[str] = None
    consult_detail_info_list: Optional[List[PromoItemConsultDetailInfo]] = None
