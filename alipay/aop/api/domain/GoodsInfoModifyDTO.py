#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.domain.RentInfoDTO import RentInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsInfoModifyDTO(AlipayModel):
    attr_ext_info_list: Optional[List[AttrExtInfoDTO]] = None
    inspect_price: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    recycle_status: Optional[str] = None
    rent_info: Optional[RentInfoDTO] = None
