#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentHouseEquipmentVO import RentHouseEquipmentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentContractViewVO(AlipayModel):
    contract_id: Optional[str] = None
    contract_notes: Optional[str] = None
    deposit_amount: Optional[str] = None
    equipment_list: Optional[List[RentHouseEquipmentVO]] = None
    landlord_id_number: Optional[str] = None
    landlord_name: Optional[str] = None
    landlord_phone: Optional[str] = None
    pay_period_type: Optional[str] = None
    rent_amount: Optional[str] = None
    rent_mouth: Optional[str] = None
    rent_start_date: Optional[str] = None
    renter_id_number: Optional[str] = None
    renter_name: Optional[str] = None
    renter_phone: Optional[str] = None
    room_address: Optional[str] = None
    room_area: Optional[str] = None
    room_notes: Optional[str] = None
    room_rent_type: Optional[str] = None
    support_no_deposit: Optional[str] = None
