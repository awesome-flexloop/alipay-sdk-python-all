#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApartmentContactInfo import ApartmentContactInfo
from alipay.aop.api.domain.ApartmentPicInfo import ApartmentPicInfo
from alipay.aop.api.domain.AreaAddressInfo import AreaAddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoomApartmentInfo(AlipayModel):
    apartment_equipment_info: Optional[str] = None
    apartment_introduce: Optional[str] = None
    apartment_name: Optional[str] = None
    apartment_pic_info: Optional[ApartmentPicInfo] = None
    area_address_info: Optional[AreaAddressInfo] = None
    contact_info_list: Optional[List[ApartmentContactInfo]] = None
