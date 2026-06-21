#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollaborateTask(AlipayModel):
    activity_desc: Optional[str] = None
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    address: Optional[str] = None
    biz_industry: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    contact_name: Optional[str] = None
    device_type: Optional[str] = None
    dispatched_time: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    installer_no: Optional[str] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    product_tags: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    sales_order_id: Optional[str] = None
    shop_name: Optional[str] = None
    smid_list: Optional[str] = None
    solution_id: Optional[str] = None
    task_no: Optional[str] = None
    task_tags: Optional[str] = None
    tel: Optional[str] = None
    using_biz_tools: Optional[str] = None
