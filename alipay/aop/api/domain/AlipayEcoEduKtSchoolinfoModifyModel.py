#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtSchoolinfoModifyModel(AlipayModel):
    bank_notify_url: Optional[str] = None
    bank_partner_id: Optional[str] = None
    bank_uid: Optional[str] = None
    bankcard_no: Optional[str] = None
    batch_no: Optional[str] = None
    card_alias_no: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    corporate_branch_pid: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    isv_name: Optional[str] = None
    isv_no: Optional[str] = None
    isv_notify_url: Optional[str] = None
    isv_phone: Optional[str] = None
    isv_pid: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    school_icon: Optional[str] = None
    school_icon_type: Optional[str] = None
    school_name: Optional[str] = None
    school_pid: Optional[str] = None
    school_stdcode: Optional[str] = None
    school_type: Optional[str] = None
    smid: Optional[str] = None
    trans_in: Optional[str] = None
    white_channel_code: Optional[str] = None
