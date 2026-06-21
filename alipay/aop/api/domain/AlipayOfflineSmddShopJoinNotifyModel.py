#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressBean import AddressBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddShopJoinNotifyModel(AlipayModel):
    audit_memo: Optional[str] = None
    audit_status: Optional[str] = None
    bank_account_type: Optional[str] = None
    bank_address: Optional[AddressBean] = None
    bank_branch_name: Optional[str] = None
    bank_card_front_pic: Optional[str] = None
    bank_card_number: Optional[str] = None
    bank_name: Optional[str] = None
    business_entity_type: Optional[str] = None
    business_environment_pic: Optional[str] = None
    business_license_end_date: Optional[str] = None
    business_license_pic: Optional[str] = None
    business_license_start_date: Optional[str] = None
    cashier_desk_pic: Optional[str] = None
    company_address: Optional[AddressBean] = None
    company_code: Optional[str] = None
    company_code_type: Optional[str] = None
    company_full_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    establishment_date: Optional[str] = None
    id_card_address: Optional[str] = None
    id_card_back_pic: Optional[str] = None
    id_card_end_date: Optional[str] = None
    id_card_front_pic: Optional[str] = None
    id_card_start_date: Optional[str] = None
    legal_person_id_number: Optional[str] = None
    legal_person_name: Optional[str] = None
    legal_person_phone: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_short_name: Optional[str] = None
    out_door_pic: Optional[str] = None
    out_order_id: Optional[str] = None
    thirdpay_mer_id: Optional[str] = None
    thirdpay_org: Optional[str] = None
