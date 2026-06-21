#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemaapieighteenRainystestQueryModel(AlipayModel):
    boolean_list: Optional[str] = None
    date_list: Optional[str] = None
    num_ext_value: Optional[str] = None
    num_must: Optional[str] = None
    num_must_list: Optional[str] = None
    num_optional: Optional[str] = None
    num_optional_list: Optional[str] = None
    price_exat_value: Optional[str] = None
    price_must: Optional[str] = None
    price_must_list: Optional[str] = None
    price_optional: Optional[str] = None
    price_optional_list: Optional[str] = None
    string_enum: Optional[str] = None
    string_must: Optional[str] = None
    string_must_list: Optional[str] = None
    string_optional: Optional[str] = None
    string_optional_list: Optional[str] = None
    string_pattern: Optional[str] = None
