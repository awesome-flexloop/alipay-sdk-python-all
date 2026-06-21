#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CorpEntity import CorpEntity
from alipay.aop.api.domain.NotaryFileVO import NotaryFileVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainMultipartyApplyModel(AlipayModel):
    apply_buc_user_no: Optional[str] = None
    biz_code: Optional[str] = None
    biz_name: Optional[str] = None
    biz_unique_id: Optional[str] = None
    corp_entity_multi_list: Optional[List[CorpEntity]] = None
    init_corp_entity: Optional[CorpEntity] = None
    notary_file_list: Optional[List[NotaryFileVO]] = None
    request_app_name: Optional[str] = None
    request_time_stamp: Optional[str] = None
    request_token: Optional[str] = None
    sign_order_type: Optional[str] = None
    submit_time: Optional[str] = None
