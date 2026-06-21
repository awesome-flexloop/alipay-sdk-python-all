#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeSchemainputparamsRainyinoutQueryModel(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    accout_ref_id_type_openid: Optional[str] = None
    boolean_01_n_select_one: Optional[str] = None
    boolean_02_n_select_one: Optional[str] = None
    date_01_n_select_one: Optional[str] = None
    date_02_n_select_one: Optional[str] = None
    num_01_n_select_one: Optional[str] = None
    num_02_n_select_one: Optional[str] = None
    open_id: Optional[str] = None
    price_01_n_select_one: Optional[str] = None
    price_02_n_select_one: Optional[str] = None
    string_01_n_select_one: Optional[str] = None
    string_02_n_select_one: Optional[str] = None
    tc_case: Optional[str] = None
    tc_mix_uid: Optional[str] = None
    tc_mix_uid_ref_openid: Optional[str] = None
    tc_not_uid: Optional[str] = None
    tc_openid_json: Optional[str] = None
    tc_pid: Optional[str] = None
    tc_smid: Optional[str] = None
    user_id: Optional[str] = None
    user_id_ref_openid: Optional[str] = None
