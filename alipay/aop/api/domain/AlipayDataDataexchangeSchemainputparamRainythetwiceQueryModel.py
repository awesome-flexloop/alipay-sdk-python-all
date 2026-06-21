#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyTheTwiceComplexTestAll import RainyTheTwiceComplexTestAll
from alipay.aop.api.domain.RainyTheTwiceComplexTestAllList import RainyTheTwiceComplexTestAllList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeSchemainputparamRainythetwiceQueryModel(AlipayModel):
    bool_list_must: Optional[str] = None
    bool_must: Optional[str] = None
    boolean_list_optional: Optional[str] = None
    boolean_optional: Optional[str] = None
    complex_list_must: Optional[List[RainyTheTwiceComplexTestAllList]] = None
    complex_must: Optional[RainyTheTwiceComplexTestAll] = None
    date_list_must: Optional[str] = None
    date_must: Optional[str] = None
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
