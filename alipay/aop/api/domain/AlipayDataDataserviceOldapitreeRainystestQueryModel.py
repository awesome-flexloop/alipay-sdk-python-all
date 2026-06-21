#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceOldapitreeRainystestQueryModel(AlipayModel):
    complex_ref: Optional[RainyComplexTypesTheFourth] = None
    idjson_open_ids: Optional[str] = None
    idtype_open_id: Optional[str] = None
    idtype_user_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_id_idtype: Optional[str] = None
