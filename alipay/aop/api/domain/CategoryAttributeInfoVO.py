#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttributeValueInfo import AttributeValueInfo
from alipay.aop.api.domain.FeatureMapVO import FeatureMapVO
from alipay.aop.api.domain.MeasureInfoVO import MeasureInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryAttributeInfoVO(AlipayModel):
    attr_code: Optional[str] = None
    attr_key: Optional[str] = None
    attr_name: Optional[str] = None
    attr_type: Optional[str] = None
    attr_value_list: Optional[List[AttributeValueInfo]] = None
    attr_value_type: Optional[str] = None
    category_id: Optional[str] = None
    custom_input: Optional[str] = None
    decided: Optional[str] = None
    feature_info: Optional[FeatureMapVO] = None
    measure_info: Optional[MeasureInfoVO] = None
    multi_select: Optional[str] = None
    required: Optional[str] = None
    status: Optional[str] = None
