#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryPoint import DeliveryPoint
from alipay.aop.api.domain.DistanceMarkupRuleDTO import DistanceMarkupRuleDTO
from alipay.aop.api.domain.EffectivePeriodDTO import EffectivePeriodDTO
from alipay.aop.api.domain.TimeMarkupRuleDTO import TimeMarkupRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryVO(AlipayModel):
    app_delivery_code: Optional[str] = None
    delivery_point_list: Optional[List[DeliveryPoint]] = None
    delivery_price: Optional[str] = None
    delivery_radius: Optional[str] = None
    delivery_time: Optional[EffectivePeriodDTO] = None
    distance_markup_rule_list: Optional[List[DistanceMarkupRuleDTO]] = None
    distance_markup_state: Optional[str] = None
    source_system: Optional[str] = None
    start_price: Optional[str] = None
    time_markup_rule_list: Optional[List[TimeMarkupRuleDTO]] = None
    time_markup_state: Optional[str] = None
    times_name: Optional[str] = None
    times_type: Optional[str] = None
