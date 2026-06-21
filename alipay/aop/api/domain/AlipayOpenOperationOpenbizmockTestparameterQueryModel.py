#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenidComplex import OpenidComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockTestparameterQueryModel(AlipayModel):
    a: Optional[str] = None
    appid_one: Optional[str] = None
    appid_out_one: Optional[str] = None
    appid_out_two: Optional[str] = None
    appid_two: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    date: Optional[str] = None
    e: Optional[str] = None
    f: Optional[str] = None
    number: Optional[str] = None
    one_uid: Optional[str] = None
    one_uid_openid: Optional[str] = None
    price: Optional[str] = None
    ss_list: Optional[str] = None
    test: Optional[OpenidComplex] = None
    test_test: Optional[OpenidComplex] = None
    two_uid: Optional[str] = None
    two_uid_openid: Optional[str] = None
    uid_one: Optional[str] = None
    uid_two: Optional[str] = None
    uidone_openid: Optional[str] = None
    uidtwo_openid: Optional[str] = None
