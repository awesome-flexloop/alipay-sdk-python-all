#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdTypeUserDetail(AlipayModel):
    expect_id_type_1: Optional[str] = None
    expect_id_type_2: Optional[str] = None
    expect_id_type_3: Optional[str] = None
    expect_list_string_open_id: Optional[str] = None
    expect_list_string_user_id: Optional[str] = None
    expect_open_id: Optional[str] = None
    expect_open_id_list: Optional[str] = None
    expect_user_id: Optional[str] = None
    expect_user_id_list: Optional[str] = None
    id_type_1: Optional[str] = None
    id_type_2: Optional[str] = None
    id_type_3: Optional[str] = None
    list_string_open_id: Optional[str] = None
    list_string_user_id: Optional[str] = None
    open_id: Optional[str] = None
    open_id_list: Optional[str] = None
    user_id: Optional[str] = None
    user_id_list: Optional[str] = None
