#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdTypeTestComplexParam(AlipayModel):
    a_id_type: Optional[str] = None
    a_open_id: Optional[str] = None
    a_user_id: Optional[str] = None
    b_id_type_list: Optional[str] = None
    b_open_id_list: Optional[str] = None
    b_user_id_list: Optional[str] = None
    expect_a_id_type: Optional[str] = None
    expect_a_open_id: Optional[str] = None
    expect_a_user_id: Optional[str] = None
    expect_b_id_type_list: Optional[str] = None
    expect_b_open_id_list: Optional[str] = None
    expect_b_user_id_list: Optional[str] = None
