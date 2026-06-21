#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyAAA import RainyAAA
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeSchemapretestfirstRainystestQueryModel(AlipayModel):
    bool_list_must: Optional[str] = None
    bool_must: Optional[str] = None
    boolean_list_optional: Optional[str] = None
    boolean_optional: Optional[str] = None
    date_list_must: Optional[str] = None
    date_must: Optional[str] = None
    demo_date: Optional[List[RainyAAA]] = None
    num_list_must: Optional[str] = None
    num_must: Optional[str] = None
    number_list_optional: Optional[str] = None
    number_optional: Optional[str] = None
    price_list_must: Optional[str] = None
    price_list_optional: Optional[str] = None
    price_must: Optional[str] = None
    price_optional: Optional[str] = None
    string_list_must: Optional[str] = None
    string_list_optional: Optional[str] = None
    string_must: Optional[str] = None
    string_optional: Optional[str] = None
    string_regex_ip: Optional[str] = None
    string_regex_num: Optional[str] = None
