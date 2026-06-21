#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoItemConsultDetailInfo import PromoItemConsultDetailInfo
from alipay.aop.api.domain.PromoSumInfo import PromoSumInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDiscountDetailInfo(AlipayModel):
    activity_consult_id: Optional[str] = None
    item_consult_detail_info_list: Optional[List[PromoItemConsultDetailInfo]] = None
    promo_amount_info_list: Optional[List[PromoSumInfo]] = None
