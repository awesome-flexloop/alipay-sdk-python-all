#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduPlacePointInfo import EduPlacePointInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducatePlaceInfoModifyModel(AlipayModel):
    employee_no_list: Optional[str] = None
    inst_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    parent_id: Optional[str] = None
    parent_out_biz_no: Optional[str] = None
    place_id: Optional[str] = None
    place_label: Optional[str] = None
    place_logo: Optional[str] = None
    place_name: Optional[str] = None
    poi: Optional[EduPlacePointInfo] = None
