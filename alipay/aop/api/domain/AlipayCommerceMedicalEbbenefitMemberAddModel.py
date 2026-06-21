#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEbbenefitMemberAddModel(AlipayModel):
    address: Optional[str] = None
    binding_hdf_service: Optional[str] = None
    city_code: Optional[str] = None
    eb_user_id: Optional[str] = None
    member_birthday: Optional[str] = None
    member_cert_type: Optional[str] = None
    member_gender: Optional[str] = None
    member_id: Optional[str] = None
    member_id_no: Optional[str] = None
    member_name: Optional[str] = None
    member_phone_no: Optional[str] = None
    out_member_id: Optional[str] = None
    out_user_id: Optional[str] = None
    rel: Optional[str] = None
    sync_type: Optional[str] = None
