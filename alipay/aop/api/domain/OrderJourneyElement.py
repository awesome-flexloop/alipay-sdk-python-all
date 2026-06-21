#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FunctionalService import FunctionalService
from alipay.aop.api.domain.JourneyLocation import JourneyLocation
from alipay.aop.api.domain.JourneyMerchantInfo import JourneyMerchantInfo
from alipay.aop.api.domain.JourneyServiceChangeInfo import JourneyServiceChangeInfo
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.UserInfomation import UserInfomation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderJourneyElement(AlipayModel):
    arrival: Optional[JourneyLocation] = None
    departure: Optional[JourneyLocation] = None
    duration: Optional[str] = None
    end_time: Optional[str] = None
    end_time_desc: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    functional_services: Optional[List[FunctionalService]] = None
    passagers: Optional[List[UserInfomation]] = None
    service_change_info: Optional[JourneyServiceChangeInfo] = None
    service_provider: Optional[JourneyMerchantInfo] = None
    start_time: Optional[str] = None
    start_time_desc: Optional[str] = None
