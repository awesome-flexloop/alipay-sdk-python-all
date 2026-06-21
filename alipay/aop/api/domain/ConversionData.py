#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConversionProperty import ConversionProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConversionData(AlipayModel):
    ad_id: Optional[str] = None
    attribute_list: Optional[List[ConversionProperty]] = None
    attributes: Optional[ConversionProperty] = None
    biz_no: Optional[str] = None
    callback_ext_info: Optional[str] = None
    cid: Optional[str] = None
    conversion_amount: Optional[str] = None
    conversion_id: Optional[str] = None
    conversion_time: Optional[str] = None
    conversion_type: Optional[str] = None
    creative_id: Optional[str] = None
    data_id: Optional[str] = None
    data_src_type: Optional[str] = None
    group_id: Optional[str] = None
    join_channel: Optional[str] = None
    plan_id: Optional[str] = None
    principal_id: Optional[str] = None
    principal_tag: Optional[str] = None
    property_list: Optional[List[ConversionProperty]] = None
    source: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    uuid: Optional[str] = None
    uuid_open_id: Optional[str] = None
    uuid_type: Optional[str] = None
