#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserAgeTagDTO import UserAgeTagDTO
from alipay.aop.api.domain.UserConsumeLevelTagDTO import UserConsumeLevelTagDTO
from alipay.aop.api.domain.UserGenderTagDTO import UserGenderTagDTO
from alipay.aop.api.domain.UserOccupationTagDTO import UserOccupationTagDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PopulationDTO(AlipayModel):
    consume_level: Optional[List[UserConsumeLevelTagDTO]] = None
    occupation: Optional[List[UserOccupationTagDTO]] = None
    user_age: Optional[List[UserAgeTagDTO]] = None
    user_gender: Optional[List[UserGenderTagDTO]] = None
