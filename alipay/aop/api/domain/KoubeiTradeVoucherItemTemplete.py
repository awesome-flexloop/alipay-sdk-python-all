#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AvailableTimeInfo import AvailableTimeInfo
from alipay.aop.api.domain.KoubeiItemDescription import KoubeiItemDescription
from alipay.aop.api.domain.UnAvailableTimeInfo import UnAvailableTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeVoucherItemTemplete(AlipayModel):
    available_time_info_list: Optional[List[AvailableTimeInfo]] = None
    buyer_notes: Optional[List[KoubeiItemDescription]] = None
    support_book: Optional[str] = None
    un_available_time_info_list: Optional[List[UnAvailableTimeInfo]] = None
    validity_period: Optional[str] = None
    validity_period_range_from: Optional[str] = None
    validity_period_range_to: Optional[str] = None
    validity_period_type: Optional[str] = None
    verify_enable_times: Optional[str] = None
    verify_frequency: Optional[str] = None
