#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetailInfo import DetailInfo
from alipay.aop.api.domain.RankCar import RankCar
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RankResult(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    car_list: Optional[List[RankCar]] = None
    count: Optional[str] = None
    descender_price: Optional[str] = None
    detail_info: Optional[DetailInfo] = None
    image: Optional[str] = None
    last_rank: Optional[str] = None
    last_rank_value: Optional[str] = None
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    rank: Optional[str] = None
    rank_data_type: Optional[str] = None
    series_id: Optional[str] = None
    series_name: Optional[str] = None
    series_new_energy_type: Optional[str] = None
    text: Optional[str] = None
