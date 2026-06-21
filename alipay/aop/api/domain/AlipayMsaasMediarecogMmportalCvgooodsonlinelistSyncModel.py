#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodInfo import GoodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalCvgooodsonlinelistSyncModel(AlipayModel):
    biz_id: Optional[str] = None
    device_id: Optional[str] = None
    effect_transaction_ids: Optional[str] = None
    external_info: Optional[str] = None
    goods_infos: Optional[List[GoodInfo]] = None
    goods_list: Optional[str] = None
    isv_pid: Optional[str] = None
    single_pad_door_pos: Optional[str] = None
    submit_time: Optional[str] = None
    template_id: Optional[str] = None
    type: Optional[str] = None
