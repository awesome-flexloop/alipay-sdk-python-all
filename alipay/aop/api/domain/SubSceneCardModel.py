#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpecialCardInfoModel import SpecialCardInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubSceneCardModel(AlipayModel):
    sub_scene_card_list: Optional[List[SpecialCardInfoModel]] = None
    sub_scene_code: Optional[str] = None
    sub_scene_code_name: Optional[str] = None
