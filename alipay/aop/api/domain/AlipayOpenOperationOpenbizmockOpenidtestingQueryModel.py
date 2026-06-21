#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenidComplex import OpenidComplex
from alipay.aop.api.domain.UserDetail import UserDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockOpenidtestingQueryModel(AlipayModel):
    appid_one: Optional[str] = None
    appid_out_one: Optional[str] = None
    appid_out_three: Optional[str] = None
    appid_out_two: Optional[str] = None
    appid_three: Optional[str] = None
    appid_two: Optional[str] = None
    extra_json: Optional[str] = None
    extra_json_1: Optional[str] = None
    lalala_openid: Optional[str] = None
    lalala_real_open_id: Optional[str] = None
    lalalala: Optional[str] = None
    one_open_id: Optional[str] = None
    one_uid: Optional[str] = None
    open_id: Optional[str] = None
    result_oneuid_original: Optional[str] = None
    test: Optional[OpenidComplex] = None
    test_json: Optional[str] = None
    test_wrong: Optional[str] = None
    three_open_id: Optional[str] = None
    three_uid: Optional[str] = None
    two_open_id: Optional[str] = None
    two_uid: Optional[str] = None
    uid_list: Optional[str] = None
    uid_list_open_id_list: Optional[str] = None
    user_detail: Optional[UserDetail] = None
    user_id: Optional[str] = None
