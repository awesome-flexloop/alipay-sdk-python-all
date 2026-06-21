#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HouseMode import HouseMode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityAffordrentalhouseUploadModel(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    detail_url: Optional[str] = None
    house_mode_list: Optional[List[HouseMode]] = None
    house_mode_num: Optional[str] = None
    house_num: Optional[str] = None
    lat: Optional[str] = None
    lng: Optional[str] = None
    source: Optional[str] = None
    source_id: Optional[str] = None
    source_name: Optional[str] = None
    status: Optional[str] = None
    tel: Optional[str] = None
    title: Optional[str] = None
