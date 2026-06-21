#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CorpEntity import CorpEntity
from alipay.aop.api.domain.NotaryFileVO import NotaryFileVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainOrderApplyModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_name: Optional[str] = None
    biz_unique_id: Optional[str] = None
    main_agent_buc_user_no: Optional[str] = None
    main_agent_person_cert_name: Optional[str] = None
    main_agent_person_cert_no: Optional[str] = None
    main_corp_entity: Optional[CorpEntity] = None
    main_corp_notify_email: Optional[str] = None
    main_corp_notify_name: Optional[str] = None
    main_corp_notify_phone: Optional[str] = None
    notary_file_list: Optional[List[NotaryFileVO]] = None
    rela_corp_entity: Optional[CorpEntity] = None
    rela_corp_notify_email: Optional[str] = None
    rela_corp_notify_phone: Optional[str] = None
    request_app_name: Optional[str] = None
    request_time_stamp: Optional[str] = None
    request_token: Optional[str] = None
    sign_order: Optional[str] = None
    submit_time: Optional[str] = None
