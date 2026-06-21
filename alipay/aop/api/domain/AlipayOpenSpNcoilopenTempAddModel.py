#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtAttributeInfo import ExtAttributeInfo
from alipay.aop.api.domain.NcoilopenAddressInfo import NcoilopenAddressInfo
from alipay.aop.api.domain.TempBusinessExtInfo import TempBusinessExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNcoilopenTempAddModel(AlipayModel):
    address_info_map: Optional[NcoilopenAddressInfo] = None
    coil_link_url: Optional[str] = None
    coil_no: Optional[str] = None
    coil_total: Optional[str] = None
    desk_no: Optional[str] = None
    ext_attr_list: Optional[List[ExtAttributeInfo]] = None
    group_no: Optional[str] = None
    position_name: Optional[str] = None
    print_qr_code_url: Optional[str] = None
    reference_id: Optional[str] = None
    temp_business_ext_info: Optional[TempBusinessExtInfo] = None
