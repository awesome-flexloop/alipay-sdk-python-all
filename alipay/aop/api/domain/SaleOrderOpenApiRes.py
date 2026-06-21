#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtAttributeInfo import ExtAttributeInfo
from alipay.aop.api.domain.LogisticsFacadeResponse import LogisticsFacadeResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleOrderOpenApiRes(AlipayModel):
    actual_delivery_time: Optional[str] = None
    combine_number: Optional[str] = None
    delivery_address: Optional[str] = None
    delivery_finish_time: Optional[str] = None
    delivery_materials_count: Optional[str] = None
    ext_attr_list: Optional[List[ExtAttributeInfo]] = None
    gmt_modified: Optional[str] = None
    logistics_facade_responses: Optional[List[LogisticsFacadeResponse]] = None
    materials_total: Optional[str] = None
    order_id: Optional[str] = None
    point_name: Optional[str] = None
    produce_finish_time: Optional[str] = None
    production_materials_count: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
