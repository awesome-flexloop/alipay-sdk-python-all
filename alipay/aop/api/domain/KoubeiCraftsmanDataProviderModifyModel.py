#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CraftsmanShopRelationOpenModel import CraftsmanShopRelationOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCraftsmanDataProviderModifyModel(AlipayModel):
    auth_code: Optional[str] = None
    avatar: Optional[str] = None
    career_begin: Optional[str] = None
    careers: Optional[str] = None
    craftsman_id: Optional[str] = None
    introduction: Optional[str] = None
    nick_name: Optional[str] = None
    out_craftsman_id: Optional[str] = None
    shop_relations: Optional[List[CraftsmanShopRelationOpenModel]] = None
    specialities: Optional[str] = None
    tel_num: Optional[str] = None
    title: Optional[str] = None
